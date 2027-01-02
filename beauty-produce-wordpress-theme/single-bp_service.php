<?php
/**
 * サービス詳細ページ。
 * トップの「提供サービス」でサービスを押したときに開く。
 *
 * @package BeautyProduce
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

get_header();

while ( have_posts() ) :
	the_post();

	$bp_post   = get_post();
	$bp_detail = bp_service_detail( $bp_post );
	$bp_icon   = get_post_meta( $bp_post->ID, 'bp_icon', true );
	$bp_short  = wp_strip_all_tags( $bp_post->post_content );
	?>

	<section class="bp-sv-hero">
		<span class="float-shape animate-float-1"
			style="top:0;right:0;width:520px;height:520px;opacity:.1;transform:translate(25%,-25%);background:radial-gradient(circle, hsl(8,40%,72%) 0%, transparent 70%);"
			aria-hidden="true"></span>

		<div class="container" style="position:relative;z-index:10;">
			<div class="bp-sv-hero__inner">
				<a class="bp-back reveal-left" href="<?php echo esc_url( home_url( '/#services' ) ); ?>">
					<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 18-6-6 6-6"/></svg>
					サービス一覧に戻る
				</a>

				<?php if ( $bp_icon ) : ?>
					<span class="bp-sv-hero__icon reveal-left" style="transition-delay:80ms;" aria-hidden="true"><?php echo esc_html( $bp_icon ); ?></span>
				<?php endif; ?>

				<p class="section-label reveal-left" style="transition-delay:120ms;">Service</p>
				<h1 class="reveal-left" style="transition-delay:160ms;"><?php the_title(); ?></h1>

				<?php if ( $bp_detail['lead'] ) : ?>
					<p class="bp-sv-hero__lead reveal-left" style="transition-delay:240ms;"><?php echo nl2br( esc_html( $bp_detail['lead'] ) ); ?></p>
				<?php elseif ( $bp_short ) : ?>
					<p class="bp-sv-hero__lead reveal-left" style="transition-delay:240ms;"><?php echo esc_html( $bp_short ); ?></p>
				<?php endif; ?>

				<?php if ( $bp_detail['time'] ) : ?>
					<p class="bp-sv-time reveal-left" style="transition-delay:320ms;"><b>所要時間</b><?php echo esc_html( $bp_detail['time'] ); ?></p>
				<?php endif; ?>
			</div>
		</div>
	</section>

	<?php if ( has_post_thumbnail() || $bp_detail['photos'] ) : ?>
		<section class="bp-section" style="background: hsl(42, 35%, 96%); padding-block: 4rem;">
			<div class="container">
				<?php if ( has_post_thumbnail() ) : ?>
					<figure class="bp-sv-photo reveal">
						<?php the_post_thumbnail( 'large', array( 'alt' => get_the_title() . 'の様子' ) ); ?>
					</figure>
				<?php endif; ?>

				<?php if ( $bp_detail['photos'] ) : ?>
					<div class="bp-sv-gallery">
						<?php foreach ( $bp_detail['photos'] as $bp_index => $bp_photo ) : ?>
							<img class="reveal" style="transition-delay:<?php echo (int) ( $bp_index * 80 ); ?>ms;"
								src="<?php echo esc_url( $bp_photo ); ?>"
								alt="<?php echo esc_attr( get_the_title() . 'の様子 ' . ( $bp_index + 1 ) ); ?>" loading="lazy" />
						<?php endforeach; ?>
					</div>
				<?php endif; ?>
			</div>
		</section>
	<?php endif; ?>

	<?php if ( $bp_detail['points'] || $bp_detail['steps'] ) : ?>
		<section class="bp-section bp-section--base">
			<div class="container">
				<div class="bp-sv-cols">
					<?php if ( $bp_detail['points'] ) : ?>
						<div class="bp-sv-block reveal">
							<span class="section-label">For You</span>
							<h2>こんな方におすすめ</h2>
							<div class="bp-pain__list">
								<?php foreach ( $bp_detail['points'] as $bp_point ) : ?>
									<div class="bp-pain__item">
										<i aria-hidden="true"></i>
										<p><?php echo esc_html( $bp_point ); ?></p>
									</div>
								<?php endforeach; ?>
							</div>
						</div>
					<?php endif; ?>

					<?php if ( $bp_detail['steps'] ) : ?>
						<div class="bp-sv-block reveal" style="transition-delay:120ms;">
							<span class="section-label">Flow</span>
							<h2>当日の流れ</h2>
							<ol class="bp-sv-steps">
								<?php foreach ( $bp_detail['steps'] as $bp_step ) : ?>
									<li><?php echo esc_html( $bp_step ); ?></li>
								<?php endforeach; ?>
							</ol>
						</div>
					<?php endif; ?>
				</div>
			</div>
		</section>
	<?php endif; ?>

	<section class="bp-section" style="background: hsl(42, 35%, 96%);">
		<div class="container bp-sv-cta">
			<div class="bp-head reveal" style="margin-bottom:2rem;">
				<span class="section-label">Reservation</span>
				<h2 class="section-title">ご予約・ご相談</h2>
				<p class="section-subtitle">気になることがあれば、お気軽にお問い合わせください。</p>
			</div>
			<div class="bp-btn-row reveal">
				<a class="btn-primary" href="<?php echo esc_url( bp_reserve_link() ); ?>">
					カウンセリングを予約する
					<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>
				</a>
			</div>

			<?php
			$bp_others = get_posts(
				array(
					'post_type'      => 'bp_service',
					'posts_per_page' => -1,
					'post__not_in'   => array( $bp_post->ID ),
					'orderby'        => array( 'menu_order' => 'ASC', 'date' => 'ASC' ),
				)
			);
			?>
			<?php if ( $bp_others ) : ?>
				<nav class="bp-sv-others" aria-label="ほかのサービス">
					<?php foreach ( $bp_others as $bp_other ) : ?>
						<a href="<?php echo esc_url( get_permalink( $bp_other ) ); ?>"><?php echo esc_html( get_the_title( $bp_other ) ); ?></a>
					<?php endforeach; ?>
				</nav>
			<?php endif; ?>
		</div>
	</section>

	<?php
endwhile;

get_footer();
